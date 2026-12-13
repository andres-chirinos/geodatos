---
type: "Dataset"
title: "Tunel_COMB_10_opt_10_F"
description: "Capa vectorial geonode:Tunel_COMB_10_opt_10_F de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/metadata.json"
    title: "Metadatos de geonode:Tunel_COMB_10_opt_10_F en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tunel_COMB_10_opt_10_F"
    alt_label:
      - "geonode:Tunel_COMB_10_opt_10_F"
      - "geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2576
      sha256: "73aa10bd88154e343ca04eda54e14318327f38af0add182cd4f5935d2e744590"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 581
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16917
      sha256: "21039af0171313f32e7f4c5690196d1546514d45343da3ad34adf93d0e5eb553"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.36333, -18.451014, -65.335595, -18.436879]
---

# Tunel_COMB_10_opt_10_F

Capa vectorial geonode:Tunel_COMB_10_opt_10_F de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Tunel_COMB_10_opt_10_F`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.36333, -18.451014, -65.335595, -18.436879]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tunel_comb_10_opt_10_f`).
[^metadata]: Metadatos de geonode:Tunel_COMB_10_opt_10_F en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tunel_comb_10_opt_10_f/datapackage.json`).
