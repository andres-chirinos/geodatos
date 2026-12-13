---
type: "Dataset"
title: "CV_AD_bairro_vila"
description: "Capa vectorial c_cv:bairro_vila de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bairro_vila"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bairro_vila)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/metadata.json"
    title: "Metadatos de c_cv:bairro_vila en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_bairro_vila"
    alt_label:
      - "c_cv:bairro_vila"
      - "geodatosbolivia_mmaya_oieau_c_cv_bairro_vila"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bairro_vila/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 797879
      sha256: "b36f703d7d2a6240ad54bc948c5f6eeab96ede2b25319553e8cec67aa947dae9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bairro_vila/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2116997
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bairro_vila/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85684
      sha256: "5e6bddedb09068462ce64c3e1b51e558e98926ba8896ff343814ed814bbef36c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.235504, 14.839883, -22.832998, 17.181653]
---

# CV_AD_bairro_vila

Capa vectorial c_cv:bairro_vila de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:bairro_vila`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_bairro_vila`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bairro_vila)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 328
- **Extensión WGS84:** `[-25.235504, 14.839883, -22.832998, 17.181653]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bairro_vila) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bairro_vila`).
[^metadata]: Metadatos de c_cv:bairro_vila en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_vila/datapackage.json`).
