---
type: "Dataset"
title: "BO_AD_EPSA"
description: "Capa vectorial c_bo:t_adorga de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_adorga"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_adorga)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/metadata.json"
    title: "Metadatos de c_bo:t_adorga en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_AD_EPSA"
    alt_label:
      - "c_bo:t_adorga"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_adorga"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_adorga/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51937
      sha256: "a0a76ac7a9f2456fd9b69656f48e029719454cac8b13bd0b86fe6198e2166989"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_adorga/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 159612
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_adorga/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39193
      sha256: "53c62c3dac56cb2ada80da5dd73dacfcfefc61d61781ae65ddcc9162ec00beb7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.09333, -22.747386, -57.735932, -10.804534]
---

# BO_AD_EPSA

Capa vectorial c_bo:t_adorga de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_adorga`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_adorga`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_adorga)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-69.09333, -22.747386, -57.735932, -10.804534]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_adorga) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_adorga`).
[^metadata]: Metadatos de c_bo:t_adorga en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_adorga/datapackage.json`).
