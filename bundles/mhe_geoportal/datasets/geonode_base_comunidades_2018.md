---
type: "Dataset"
title: "Base_Comunidades_2018"
description: "Capa vectorial geonode:Base_Comunidades_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/metadata.json"
    title: "Metadatos de geonode:Base_Comunidades_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Base_Comunidades_2018"
    alt_label:
      - "geonode:Base_Comunidades_2018"
      - "geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1235865
      sha256: "60a5b7ed103bc41eb5745f4bdd0f32f78097ef263f805e6fdd141f102a2721d0"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8569144
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 376059
      sha256: "fdd281f47c6b8452790ce571dba0f0e75f5ddfda80e2ba6898a0139928957165"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Base_Comunidades_2018

Capa vectorial geonode:Base_Comunidades_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Base_Comunidades_2018`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22394
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_base_comunidades_2018`).
[^metadata]: Metadatos de geonode:Base_Comunidades_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_base_comunidades_2018/datapackage.json`).
