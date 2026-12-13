---
type: "Dataset"
title: "CV_AD_bairro_cidade"
description: "Capa vectorial c_cv:bairro_cidade de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/metadata.json"
    title: "Metadatos de c_cv:bairro_cidade en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_bairro_cidade"
    alt_label:
      - "c_cv:bairro_cidade"
      - "geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1702694
      sha256: "34a77ae67bab316008ac5c2f2a29222e621d24c19f755396310405e10f8c42bf"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4619692
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 140723
      sha256: "7ac49efe7e26260d4d4874735112c4e3c3624a9acffd2876cd66bfd45acfbed0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.131943, 14.864901, -22.838131, 17.205161]
---

# CV_AD_bairro_cidade

Capa vectorial c_cv:bairro_cidade de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:bairro_cidade`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 580
- **Extensión WGS84:** `[-25.131943, 14.864901, -22.838131, 17.205161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bairro_cidade`).
[^metadata]: Metadatos de c_cv:bairro_cidade en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bairro_cidade/datapackage.json`).
