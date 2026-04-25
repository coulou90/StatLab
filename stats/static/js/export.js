$(document).ready(function() {
    $("#exportPdfBtn").click(function() {
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF('landscape');
        html2canvas(document.getElementById("results"), { scale: 2 }).then(canvas => {
            const imgData = canvas.toDataURL('image/png');
            const imgWidth = 280;
            const imgHeight = canvas.height * imgWidth / canvas.width;
            doc.addImage(imgData, 'PNG', 15, 0, imgWidth, imgHeight);
            doc.save('statistiques.pdf');
        });
    });

    $("#exportImageBtn").click(function() {
        html2canvas(document.getElementById("results"), { scale: 2 }).then(canvas => {
            const link = document.createElement('a');
            link.download = 'statistiques.png';
            link.href = canvas.toDataURL();
            link.click();
        });
    });
});