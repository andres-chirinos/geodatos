---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Zonas Urbanas, Bolivia"
description: "Estructuras urbanas mayores a dos hectáreas en la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a diciembre 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas)"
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
      es: "Plan Director de la Cuenca Río Guadalquivir - Zonas Urbanas, Bolivia"
    alt_label:
      - "mdmaya:CGuadalquivir_Manchas_Urbanas"
      - "geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas/mdmaya:CGuadalquivir_Manchas_Urbanas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41449
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Guadalquivir - Zonas Urbanas, Bolivia

Estructuras urbanas mayores a dos hectáreas en la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a diciembre 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CGuadalquivir_Manchas_Urbanas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas`](https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas) (`https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_Manchas_Urbanas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
