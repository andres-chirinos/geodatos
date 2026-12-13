---
type: "Dataset"
title: "CV_SW_bacias_hidrograficas_st"
description: "Capa vectorial c_cv:bacias_hidrograficas_st de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/metadata.json"
    title: "Metadatos de c_cv:bacias_hidrograficas_st en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_SW_bacias_hidrograficas_st"
    alt_label:
      - "c_cv:bacias_hidrograficas_st"
      - "geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 326407
      sha256: "7a2b9a09e4661ea13c25fb0b305345b502398c4dd382aadee3576dd8bf744a32"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 721923
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120014
      sha256: "f1782c76b75f5d1e6d0d1e896670bba9615782738af22c0355b7b581f85cc777"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-23.78163, 14.899828, -23.428698, 15.340471]
---

# CV_SW_bacias_hidrograficas_st

Capa vectorial c_cv:bacias_hidrograficas_st de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:bacias_hidrograficas_st`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-23.78163, 14.899828, -23.428698, 15.340471]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bacias_hidrograficas_st`).
[^metadata]: Metadatos de c_cv:bacias_hidrograficas_st en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacias_hidrograficas_st/datapackage.json`).
