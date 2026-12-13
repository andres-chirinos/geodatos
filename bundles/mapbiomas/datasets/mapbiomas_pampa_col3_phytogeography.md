---
type: "Dataset"
title: "phytogeography"
description: "Capa vectorial mapbiomas-pampa-col3:phytogeography de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/metadata.json"
    title: "Metadatos de mapbiomas-pampa-col3:phytogeography en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phytogeography"
    alt_label:
      - "mapbiomas-pampa-col3:phytogeography"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 503274
      sha256: "b30260e7492c5916e1f1e2574de2f62554e4ad8ab632ba6d6fca112d51ac46e0"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1867062
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 137495
      sha256: "5ef7cfb137408041211b373532b7581ec103b4c9d523fe0da4fe88f6e66979dc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0045, -50.0527, -27.3054]
---

# phytogeography

Capa vectorial mapbiomas-pampa-col3:phytogeography de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa-col3:phytogeography`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.2865, -39.0045, -50.0527, -27.3054]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_phytogeography`).
[^metadata]: Metadatos de mapbiomas-pampa-col3:phytogeography en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_phytogeography/datapackage.json`).
