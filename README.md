```bash
helm install counter-uat counter-full/ --create-namespace --namespace counter
kubectl -n counter port-forward --address 0.0.0.0 svc/counter-uat-service 8080:80
```
