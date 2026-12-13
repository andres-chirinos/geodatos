---
type: "Dataset"
title: "Redes de salud de Bolivia, 2012"
description: "Esta mapa muestra la delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud y deportes con datos actualizados al…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/metadata.json"
    title: "Metadatos de geonode:redesdesalud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de salud de Bolivia, 2012"
    alt_label:
      - "geonode:redesdesalud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5814027
      sha256: "76cdfa6ad2d23f6f81eadb2d62da7e7f56481b906124ec63d8fdabed9a4a716f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14321166
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 808118
      sha256: "2661323e6c2753487dddca498ff3fe0ca6274a742fd811477ebb635495a9de6f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643061, -22.902959, -57.453238, -9.666018]
---

# Redes de salud de Bolivia, 2012

Esta mapa muestra la delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud y deportes con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:redesdesalud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-69.643061, -22.902959, -57.453238, -9.666018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redesdesalud`).
[^metadata]: Metadatos de geonode:redesdesalud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redesdesalud/datapackage.json`).
