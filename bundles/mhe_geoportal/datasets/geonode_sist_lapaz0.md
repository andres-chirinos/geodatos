---
type: "Dataset"
title: "Sist_lapaz"
description: "Capa vectorial geonode:Sist_lapaz0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/metadata.json"
    title: "Metadatos de geonode:Sist_lapaz0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sist_lapaz"
    alt_label:
      - "geonode:Sist_lapaz0"
      - "geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89305
      sha256: "0654a3f77d7a495430f9cf671f181ef2c1400526877ca15e0d0745a7d27e530e"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 266752
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39538
      sha256: "77f2df64ab16f255deef800a4d94c1ad054e3460d1ee5130cfd7e00becb2ad11"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -17.96927, -66.220322, -15.505]
---

# Sist_lapaz

Capa vectorial geonode:Sist_lapaz0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Sist_lapaz0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-69.034084, -17.96927, -66.220322, -15.505]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sist_lapaz0`).
[^metadata]: Metadatos de geonode:Sist_lapaz0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_lapaz0/datapackage.json`).
