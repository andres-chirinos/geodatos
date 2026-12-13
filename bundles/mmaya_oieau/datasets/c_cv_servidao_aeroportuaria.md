---
type: "Dataset"
title: "CV_AD_servidao_aeroportuaria"
description: "Capa vectorial c_cv:servidao_aeroportuaria de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/metadata.json"
    title: "Metadatos de c_cv:servidao_aeroportuaria en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_servidao_aeroportuaria"
    alt_label:
      - "c_cv:servidao_aeroportuaria"
      - "geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 120017
      sha256: "33429a98a295d3f4fa1b901aa8cf0fb4326b4db2a8202f6237a2aeb22883b71a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357924
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56939
      sha256: "fcd398c04dae2df83c517b618e87b4bf7ba9679eba1a38886410581e01a42d25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.228296, 14.71908, -22.71556, 16.999995]
---

# CV_AD_servidao_aeroportuaria

Capa vectorial c_cv:servidao_aeroportuaria de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:servidao_aeroportuaria`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 324
- **Extensión WGS84:** `[-25.228296, 14.71908, -22.71556, 16.999995]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_servidao_aeroportuaria`).
[^metadata]: Metadatos de c_cv:servidao_aeroportuaria en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_servidao_aeroportuaria/datapackage.json`).
