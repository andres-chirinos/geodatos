---
type: "Dataset"
title: "CV_AD_sub_zona0"
description: "Capa vectorial c_cv:sub_zona0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_sub_zona0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_sub_zona0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/metadata.json"
    title: "Metadatos de c_cv:sub_zona0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_sub_zona0"
    alt_label:
      - "c_cv:sub_zona0"
      - "geodatosbolivia_mmaya_oieau_c_cv_sub_zona0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_sub_zona0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36547
      sha256: "3b02d2957803e977bcdd4dbb78f4797ee96a62ae310c6a36c808cdb952f6469a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_sub_zona0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92491
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_sub_zona0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27946
      sha256: "a71853fe2b360b9581a82471e76a38c0272dc26f5198e84228bd7f521378cc91"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.935492, 16.850077, -24.875623, 16.900554]
---

# CV_AD_sub_zona0

Capa vectorial c_cv:sub_zona0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:sub_zona0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_sub_zona0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_sub_zona0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4826`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-24.935492, 16.850077, -24.875623, 16.900554]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_sub_zona0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_sub_zona0`).
[^metadata]: Metadatos de c_cv:sub_zona0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_sub_zona0/datapackage.json`).
