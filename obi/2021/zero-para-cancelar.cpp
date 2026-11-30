// Zero para Cancelar
// OBI 2021 · Fase 1 · Nível 1, Nível 2, Sênior — https://neps.academy/br/exercise/1486
// Tópico: Pilha

#include <bits/stdc++.h>

using namespace std;

int main() {
	int n;
    cin >> n;
    vector<int> nums;

    for (int i = 1; i <= n; i++){
        int x;
        cin >> x;
        if (x != 0) {
            nums.push_back(x);
        }
        else {
            if (!nums.empty()){
                nums.pop_back();
            }
    }
    }
    int soma = 0;
    for (int i = 0; i < nums.size(); i++){
        soma += nums[i];
    }

    cout << soma;

    }
