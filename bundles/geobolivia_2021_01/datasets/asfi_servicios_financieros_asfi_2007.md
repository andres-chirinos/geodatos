---
type: "Dataset"
title: "Cobertura de Servicios Financieros por Municipio a Diciembre 2007. Bolivia"
description: "Muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta diciembre del 2007, donde se observa 79 municipios con cobertura financiera y 260 con nula cobertura financiera. La cobertura alcanzaba al 25%. Información obtenida de la Autoridad de Supervisión del Sistema…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/asfi.Servicios_Financieros_ASFI_2007"
    title: "Ítem archivado en Archive.org (asfi.Servicios_Financieros_ASFI_2007)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Servicios Financieros por Municipio a Diciembre 2007. Bolivia"
    alt_label:
      - "asfi:Servicios_Financieros_ASFI_2007"
      - "asfi.Servicios_Financieros_ASFI_2007"
  distributions:
    - ref: "https://archive.org/download/asfi.Servicios_Financieros_ASFI_2007/asfi:Servicios_Financieros_ASFI_2007.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20323176
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cobertura de Servicios Financieros por Municipio a Diciembre 2007. Bolivia

Muestra la cobertura de servicios financieros por municipio en el territorio nacional hasta diciembre del 2007, donde se observa 79 municipios con cobertura financiera y 260 con nula cobertura financiera. La cobertura alcanzaba al 25%. Información obtenida de la Autoridad de Supervisión del Sistema Financiero (ASFI) al 16 de septiembre del 2019.

## Ficha técnica

- **Capa original:** `asfi:Servicios_Financieros_ASFI_2007`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`asfi.Servicios_Financieros_ASFI_2007`](https://archive.org/details/asfi.Servicios_Financieros_ASFI_2007)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (asfi.Servicios_Financieros_ASFI_2007) (`https://archive.org/details/asfi.Servicios_Financieros_ASFI_2007`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
