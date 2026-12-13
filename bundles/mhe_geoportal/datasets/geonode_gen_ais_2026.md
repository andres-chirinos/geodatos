---
type: "Dataset"
title: "Gen_Ais_2026"
description: "Capa vectorial geonode:Gen_Ais_2026 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/metadata.json"
    title: "Metadatos de geonode:Gen_Ais_2026 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gen_Ais_2026"
    alt_label:
      - "geonode:Gen_Ais_2026"
      - "geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4797
      sha256: "40e0dea68e559e2daaf2cd57ff3cf52946fc6b2fdaccfe8c2515713b52e98d91"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10234
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23134
      sha256: "365c7b97e88a85edee5139dcdd785042e26f8c6b13cd4e9a3b61b4e475048360"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.776998, -19.780152, -57.749263, -10.537381]
---

# Gen_Ais_2026

Capa vectorial geonode:Gen_Ais_2026 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Gen_Ais_2026`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-68.776998, -19.780152, -57.749263, -10.537381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2026`).
[^metadata]: Metadatos de geonode:Gen_Ais_2026 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2026/datapackage.json`).
