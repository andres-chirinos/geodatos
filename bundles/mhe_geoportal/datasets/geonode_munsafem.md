---
type: "Dataset"
title: "MunsAFEM"
description: "Capa vectorial geonode:MunsAFEM de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_munsafem"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_munsafem)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/metadata.json"
    title: "Metadatos de geonode:MunsAFEM en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MunsAFEM"
    alt_label:
      - "geonode:MunsAFEM"
      - "geodatosbolivia_mhe_geoportal_geonode_munsafem"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_munsafem/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 343512
      sha256: "150ad8b5ce548053d09beca728f4e4eb2133dc208b232bd27bf99bee4a90cb59"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_munsafem/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 822783
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_munsafem/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113079
      sha256: "01a3645789d5b6ca525306e4c8f86abb9e29d702f72d35d2644850df441d9b8b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -12.500775, -65.28681, -9.669633]
---

# MunsAFEM

Capa vectorial geonode:MunsAFEM de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MunsAFEM`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_munsafem`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_munsafem)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.574807, -12.500775, -65.28681, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_munsafem) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_munsafem`).
[^metadata]: Metadatos de geonode:MunsAFEM en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_munsafem/datapackage.json`).
