from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

app = Flask(__name__)
CORS(app)  # habilitar CORS

@app.route("/emitir-nota", methods=["POST"])
def emitir_nota():
    data = request.get_json()
    if not data:
        return jsonify({"erro": "Nenhum dado recebido"}), 400

    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Nota Fiscal Avulsa - Pessoa Física")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 90, f"Emitido em: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    y = height - 140
    c.drawString(50, y, f"Nome: {data.get('nome', '')}"); y -= 20
    c.drawString(50, y, f"CPF: {data.get('cpf', '')}"); y -= 20
    c.drawString(50, y, f"E-mail: {data.get('email', '')}"); y -= 20
    c.drawString(50, y, f"Telefone: {data.get('phone', '')}"); y -= 30
    c.drawString(50, y, f"Descrição do Serviço: {data.get('descricao', '')}"); y -= 40
    c.drawString(50, y, f"Data da Prestação: {data.get('data_prestacao', '')}"); y -= 30
    c.drawString(50, y, f"Valor Bruto: R$ {float(data.get('valor', 0)):.2f}"); y -= 20
    c.drawString(50, y, f"ISS: {float(data.get('iss', 0))}% (R$ {float(data.get('iss_valor', 0)):.2f})"); y -= 20
    c.drawString(50, y, f"Valor Líquido: R$ {float(data.get('valor_liquido', 0)):.2f}")

    c.setFont("Helvetica-Oblique", 10)
    c.drawString(50, 50, "Documento gerado automaticamente via sistema demonstrativo.")

    c.showPage()
    c.save()
    buffer.seek(0)

    filename = f"nota-avulsa-{data.get('cpf','').replace('.', '').replace('-', '')}.pdf"
    return send_file(buffer, as_attachment=True, download_name=filename, mimetype="application/pdf")

if __name__ == "__main__":
    app.run(debug=True)
