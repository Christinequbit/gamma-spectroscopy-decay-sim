void primer_histograma() {
    TCanvas *c1 = new TCanvas("c1", "Espectro CERN ROOT", 800, 600);
    TH1F *hist = new TH1F("h_Tb149", "CERN ROOT: Tb-149 Photopeak Gaussian Fit;Gamma Energy (keV);Counts", 100, 150, 180);

    TRandom3 rng(42);
    for (int i = 0; i < 5000; i++) {
        hist->Fill(rng.Gaus(165.0, 0.8));
    }

    hist->SetLineColor(kBlue + 2);
    hist->SetFillColorAlpha(kAzure - 9, 0.4);
    hist->Fit("gaus");
    hist->Draw();

    c1->SaveAs("root_tb149_fit.png");
}
