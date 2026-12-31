import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { ItemCatalogo } from '../../models/item-catalogo';

@Injectable({
  providedIn: 'root',
})
export class Catalogos {
  private http = inject(HttpClient);
  private baseUrl = environment.apiUrl+'/Catalogos';

  getEstadoFinanciero(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatEstadoFinancieroList/');
  }
  getMonedas(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatMonedaList/');
  }
  getNaturaleza(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatNaturalezaList/')
  }
  getReglaMapping(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatReglaMappingList/')
  }
  getTipoCuenta(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatTipoCuentaList/')
  }
  getTipoMapping(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatTipoMappingList/')
  }
  getNivelJerarquico(){
    return this.http.get<ItemCatalogo[]>(this.baseUrl+'/CatNivelJerarquicoList/')
  }
}
