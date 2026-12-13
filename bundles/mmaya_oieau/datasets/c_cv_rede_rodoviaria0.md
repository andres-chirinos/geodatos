---
type: "Dataset"
title: "CV_ENV_rede_rodoviaria0"
description: "Capa vectorial c_cv:rede_rodoviaria0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/metadata.json"
    title: "Metadatos de c_cv:rede_rodoviaria0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_rede_rodoviaria0"
    alt_label:
      - "c_cv:rede_rodoviaria0"
      - "geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13289
      sha256: "b88b95f61ce5b522019420f71c56d31bc636cc6a4a59d07214e192cf534d335e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27152
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20947
      sha256: "a118cf6f5f538c205b71a57c52cfa65a4085e6c9c3a1df9ea456549baf89b475"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.891438, 16.848431, -24.864769, 16.863875]
---

# CV_ENV_rede_rodoviaria0

Capa vectorial c_cv:rede_rodoviaria0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:rede_rodoviaria0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-24.891438, 16.848431, -24.864769, 16.863875]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_rede_rodoviaria0`).
[^metadata]: Metadatos de c_cv:rede_rodoviaria0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rede_rodoviaria0/datapackage.json`).
