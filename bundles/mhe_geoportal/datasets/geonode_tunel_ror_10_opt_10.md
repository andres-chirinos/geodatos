---
type: "Dataset"
title: "Tunel_RoR_10_opt_10"
description: "Capa vectorial geonode:Tunel_RoR_10_opt_10 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/metadata.json"
    title: "Metadatos de geonode:Tunel_RoR_10_opt_10 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tunel_RoR_10_opt_10"
    alt_label:
      - "geonode:Tunel_RoR_10_opt_10"
      - "geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3260
      sha256: "36e2416b5f41ddc4defbe52c91e48d9ccea0dd910fc832b4337d1f42952bb7ad"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2435
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19141
      sha256: "a0b18f1631bef4f085e58d79eee9f8db08c6204c520e7024dc1962f6dd6896a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199174, -21.826189, -64.417917, -15.781997]
---

# Tunel_RoR_10_opt_10

Capa vectorial geonode:Tunel_RoR_10_opt_10 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Tunel_RoR_10_opt_10`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.199174, -21.826189, -64.417917, -15.781997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tunel_ror_10_opt_10`).
[^metadata]: Metadatos de geonode:Tunel_RoR_10_opt_10 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_ror_10_opt_10/datapackage.json`).
