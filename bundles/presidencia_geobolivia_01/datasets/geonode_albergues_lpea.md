---
type: "Dataset"
title: "Albergues de las ciudades de La Paz y El Alto, 2011"
description: "Este mapa representa la ubicación geográfica de los campos deportivos y de las casas comunales que son utilizadas como albergues en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Pe…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/metadata.json"
    title: "Metadatos de geonode:albergues_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Albergues de las ciudades de La Paz y El Alto, 2011"
    alt_label:
      - "geonode:albergues_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28432
      sha256: "25703e5a26d2791ef551612f6c8a95449ef86c8b8885810e6fec0e09bc74cbc7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 159570
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39683
      sha256: "e7e825e084dcdc02bc84ca255f1fa90e01410af99949d12121244767fcf1a0e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.243811, -16.594024, -68.029908, -16.441929]
---

# Albergues de las ciudades de La Paz y El Alto, 2011

Este mapa representa la ubicación geográfica de los campos deportivos y de las casas comunales que son utilizadas como albergues en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:albergues_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 381
- **Extensión WGS84:** `[-68.243811, -16.594024, -68.029908, -16.441929]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_albergues_lpea`).
[^metadata]: Metadatos de geonode:albergues_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_albergues_lpea/datapackage.json`).
