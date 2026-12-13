---
type: "Dataset"
title: "MediaTen_2020"
description: "Capa vectorial geonode:MediaTen_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediaten_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/metadata.json"
    title: "Metadatos de geonode:MediaTen_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MediaTen_2020"
    alt_label:
      - "geonode:MediaTen_2020"
      - "geodatosbolivia_mhe_geoportal_geonode_mediaten_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15150165
      sha256: "ffad01626061a5f0c1e2deafd95991de1b48a6045d793bcc799a438fbe6c95a9"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39977661
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3416431
      sha256: "e2c7a4deaddc6e30dfa8b80e03f89ca220528c491951a29fa631b0a8dcc8dc6a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -22.865041, -57.700456, -10.522061]
---

# MediaTen_2020

Capa vectorial geonode:MediaTen_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MediaTen_2020`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mediaten_2020`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 730
- **Extensión WGS84:** `[-69.593128, -22.865041, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediaten_2020) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020`).
[^metadata]: Metadatos de geonode:MediaTen_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020/datapackage.json`).
