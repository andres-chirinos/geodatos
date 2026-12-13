---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Ecorregiones, Bolivia"
description: "muestra información de cobertura de Ecorregiones en la Cuenca del Plan Director del Río Grande, presente las siguientes categorías: Puna Norteña, Amazonia, Sabana Inundable, Bosque Chiquitano, Gran Chaco, Yungas, Bosque Tucumano - Boliviano, Chaco serrano y Bosque Interandinos. Dato del Viceministe…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioGrande_Ecoregiones"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Ecoregiones)"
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
      es: "Plan Director de la Cuenca Río Grande - Ecorregiones, Bolivia"
    alt_label:
      - "mdmaya:CRioGrande_Ecoregiones"
      - "geobolivia_mdmaya.CRioGrande_Ecoregiones"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioGrande_Ecoregiones/mdmaya:CRioGrande_Ecoregiones.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3623270
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Grande - Ecorregiones, Bolivia

muestra información de cobertura de Ecorregiones en la Cuenca del Plan Director del Río Grande, presente las siguientes categorías: Puna Norteña, Amazonia, Sabana Inundable, Bosque Chiquitano, Gran Chaco, Yungas, Bosque Tucumano - Boliviano, Chaco serrano y Bosque Interandinos. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CRioGrande_Ecoregiones`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioGrande_Ecoregiones`](https://archive.org/details/geobolivia_mdmaya.CRioGrande_Ecoregiones)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Ecoregiones) (`https://archive.org/details/geobolivia_mdmaya.CRioGrande_Ecoregiones`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
