---
type: "Dataset"
title: "tramodistribucion"
description: "Capa vectorial geonode:tramodistribucion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tramodistribucion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tramodistribucion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/metadata.json"
    title: "Metadatos de geonode:tramodistribucion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tramodistribucion"
    alt_label:
      - "geonode:tramodistribucion"
      - "geodatosbolivia_mhe_geoportal_geonode_tramodistribucion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tramodistribucion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1133291
      sha256: "111b42391e65d99abc3a81e0d3422dee5df489a8792b73490116aeb8f749fc8f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tramodistribucion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14842703
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_tramodistribucion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 270374
      sha256: "1edee4a68b055d0a6ea5011f338a6a9f5adc58db954e46447e9b7fd151bf1257"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.015376, -19.857005, -66.224836, -16.553507]
---

# tramodistribucion

Capa vectorial geonode:tramodistribucion de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:tramodistribucion`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_tramodistribucion`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tramodistribucion)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13514
- **Extensión WGS84:** `[-69.015376, -19.857005, -66.224836, -16.553507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_tramodistribucion) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_tramodistribucion`).
[^metadata]: Metadatos de geonode:tramodistribucion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_tramodistribucion/datapackage.json`).
