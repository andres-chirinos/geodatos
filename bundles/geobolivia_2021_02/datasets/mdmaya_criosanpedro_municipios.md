---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Municipios, Bolivia"
description: "muestra los 19 municipios que conforman la cuenca del río San Pedro. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioSanPedro_Municipios"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioSanPedro_Municipios)"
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
      es: "Plan Director Cuenca Río San Pedro - Municipios, Bolivia"
    alt_label:
      - "mdmaya:CRioSanPedro_Municipios"
      - "geobolivia_mdmaya.CRioSanPedro_Municipios"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioSanPedro_Municipios/mdmaya:CRioSanPedro_Municipios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1049511
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director Cuenca Río San Pedro - Municipios, Bolivia

muestra los 19 municipios que conforman la cuenca del río San Pedro. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `mdmaya:CRioSanPedro_Municipios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioSanPedro_Municipios`](https://archive.org/details/geobolivia_mdmaya.CRioSanPedro_Municipios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioSanPedro_Municipios) (`https://archive.org/details/geobolivia_mdmaya.CRioSanPedro_Municipios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
