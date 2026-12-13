---
type: "Dataset"
title: "agu_lim_tdps"
description: "Capa vectorial geonode:agu_lim_tdps de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/metadata.json"
    title: "Metadatos de geonode:agu_lim_tdps en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "agu_lim_tdps"
    alt_label:
      - "geonode:agu_lim_tdps"
      - "geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3253547
      sha256: "ffa6c079399e81f49bc0c1dadf8826286ddddfbebbd05047741fccd940701366"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6485738
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118759, -20.231673, -66.344683, -14.057225]
---

# agu_lim_tdps

Capa vectorial geonode:agu_lim_tdps de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:agu_lim_tdps`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-71.118759, -20.231673, -66.344683, -14.057225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_lim_tdps`).
[^metadata]: Metadatos de geonode:agu_lim_tdps en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_lim_tdps/datapackage.json`).
