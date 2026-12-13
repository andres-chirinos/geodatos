---
type: "Dataset"
title: "mediatension0"
description: "Capa vectorial geonode:mediatension0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediatension0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediatension0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/metadata.json"
    title: "Metadatos de geonode:mediatension0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mediatension0"
    alt_label:
      - "geonode:mediatension0"
      - "geodatosbolivia_mhe_geoportal_geonode_mediatension0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediatension0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2850202
      sha256: "ce57208a6061e1e2e1c4f92d18cec86bd7f173850b05596d40e17ed02f8ac051"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediatension0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7057125
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediatension0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 729135
      sha256: "d3ab2af72539cfde50a931eb969fc27d1dca7fd7f69ddcfd78d2c3f47cf54ca9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.708227, -20.976134, -57.700456, -15.173399]
---

# mediatension0

Capa vectorial geonode:mediatension0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mediatension0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mediatension0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediatension0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 220
- **Extensión WGS84:** `[-64.708227, -20.976134, -57.700456, -15.173399]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediatension0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediatension0`).
[^metadata]: Metadatos de geonode:mediatension0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension0/datapackage.json`).
