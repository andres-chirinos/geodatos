---
type: "Dataset"
title: "reddebaja"
description: "Capa vectorial geonode:reddebaja de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_reddebaja"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_reddebaja)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/metadata.json"
    title: "Metadatos de geonode:reddebaja en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "reddebaja"
    alt_label:
      - "geonode:reddebaja"
      - "geodatosbolivia_mhe_geoportal_geonode_reddebaja"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_reddebaja/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5620964
      sha256: "328b382660a62f6d8037345273a917164ac0a7f9c61d0b9a8e2749e4d46a3fe3"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_reddebaja/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 86563368
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_reddebaja/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 417694
      sha256: "9f321de6c95aaf598124d263e4effb88772a21d5c4d6642ba51be2be2cb752a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.016417, -19.858979, -66.224514, -16.551927]
---

# reddebaja

Capa vectorial geonode:reddebaja de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:reddebaja`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_reddebaja`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_reddebaja)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76298
- **Extensión WGS84:** `[-69.016417, -19.858979, -66.224514, -16.551927]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_reddebaja) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_reddebaja`).
[^metadata]: Metadatos de geonode:reddebaja en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_reddebaja/datapackage.json`).
