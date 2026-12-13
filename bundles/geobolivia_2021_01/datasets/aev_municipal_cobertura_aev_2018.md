---
type: "Dataset"
title: "Municipios Atendidos en Viviendas por Departamento desde 2006 al 2018, Bolivia"
description: "Muestra la cantidad de municipios atendidos por departamento alcanzando una cobertura del 100% en los departamentos de Beni, Chuquisaca, Cochabamba, Potosí y Tarija. A nivel nacional se logro atender a 329 municipios que representa el 97 % de cobertura respecto a los 339 municipios del Estado Pluri…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_aev.Municipal_Cobertura_AEV_2018"
    title: "Ítem archivado en Archive.org (geobolivia_aev.Municipal_Cobertura_AEV_2018)"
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
      es: "Municipios Atendidos en Viviendas por Departamento desde 2006 al 2018, Bolivia"
    alt_label:
      - "aev:Municipal_Cobertura_AEV_2018"
      - "geobolivia_aev.Municipal_Cobertura_AEV_2018"
  distributions:
    - ref: "https://archive.org/download/geobolivia_aev.Municipal_Cobertura_AEV_2018/aev:Municipal_Cobertura_AEV_2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8430060
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios Atendidos en Viviendas por Departamento desde 2006 al 2018, Bolivia

Muestra la cantidad de municipios atendidos por departamento alcanzando una cobertura del 100% en los departamentos de Beni, Chuquisaca, Cochabamba, Potosí y Tarija. A nivel nacional se logro atender a 329 municipios que representa el 97 % de cobertura respecto a los 339 municipios del Estado Plurinacional de Bolivia, con los programas de vivienda social: Programa de Vivienda Social y Solidaria (PVS), Unidad Ejecutora de Viviendas de Emergencia (UEVE) y Agencia Estatal de Vivienda (AEVIVIENDA) . Dato de la Agencia Estatal de Vivienda a diciembre 2018.

## Ficha técnica

- **Capa original:** `aev:Municipal_Cobertura_AEV_2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_aev.Municipal_Cobertura_AEV_2018`](https://archive.org/details/geobolivia_aev.Municipal_Cobertura_AEV_2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_aev.Municipal_Cobertura_AEV_2018) (`https://archive.org/details/geobolivia_aev.Municipal_Cobertura_AEV_2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
