import { ComponentFixture, TestBed } from '@angular/core/testing';

import { CuentasLista } from './cuentas-lista';

describe('CuentasLista', () => {
  let component: CuentasLista;
  let fixture: ComponentFixture<CuentasLista>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [CuentasLista],
    }).compileComponents();

    fixture = TestBed.createComponent(CuentasLista);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
