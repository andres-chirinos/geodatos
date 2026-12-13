---
type: "Dataset"
title: "Puntos_intake_COMB_10_opt_10_F"
description: "Capa vectorial geonode:Puntos_intake_COMB_10_opt_10_F de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/metadata.json"
    title: "Metadatos de geonode:Puntos_intake_COMB_10_opt_10_F en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos_intake_COMB_10_opt_10_F"
    alt_label:
      - "geonode:Puntos_intake_COMB_10_opt_10_F"
      - "geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3600
      sha256: "0eb4f4e9da16749df55c85c45d401c6ed24ebe23629cbd191fd06e28a0d5d98c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 711
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16734
      sha256: "ac3b04a61667d1fc153a8d52dea6fc0b007737cbf08b091d5908a12aeaa1d941"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.36333, -18.436879, -65.36333, -18.436879]
---

# Puntos_intake_COMB_10_opt_10_F

Capa vectorial geonode:Puntos_intake_COMB_10_opt_10_F de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Puntos_intake_COMB_10_opt_10_F`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.36333, -18.436879, -65.36333, -18.436879]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puntos_intake_comb_10_opt_10_f`).
[^metadata]: Metadatos de geonode:Puntos_intake_COMB_10_opt_10_F en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puntos_intake_comb_10_opt_10_f/datapackage.json`).
