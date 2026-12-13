---
type: "Dataset"
title: "UEPS2"
description: "Capa vectorial geonode:UEPS2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ueps2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ueps2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/metadata.json"
    title: "Metadatos de geonode:UEPS2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UEPS2"
    alt_label:
      - "geonode:UEPS2"
      - "geodatosbolivia_mhe_geoportal_geonode_ueps2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ueps2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6418
      sha256: "af025007081b7904fd63a0570a83b71bb612499c794ff3e92bf6bb36ccbf1d60"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ueps2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13139
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ueps2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24195
      sha256: "cd0c251a488a273d475f4ee9fb3807fb2d0f74baa38f79ba5809434a1087730f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.376533, -17.941233, -68.577317, -17.242383]
---

# UEPS2

Capa vectorial geonode:UEPS2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:UEPS2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_ueps2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ueps2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.376533, -17.941233, -68.577317, -17.242383]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ueps2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ueps2`).
[^metadata]: Metadatos de geonode:UEPS2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ueps2/datapackage.json`).
