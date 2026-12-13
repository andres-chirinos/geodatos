---
type: "Dataset"
title: "Rellenos sanitarios de las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la ubicación geográfica e informacion sobre los rellenos sanitarios utilizados por los municipios de La Paz y El Alto siendo una técnica de disposición final de los residuos solidos en el suelo que no genera peligro para la salud o la seguridad pública. Elaborado por el Program…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/metadata.json"
    title: "Metadatos de geonode:rellenos_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rellenos sanitarios de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:rellenos_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5180
      sha256: "8a995ca5adf41df790517c0f0557c964a60652219955496b3d37fe6a4b8ff6dc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1877
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18904
      sha256: "8d4fe31fb74301c4ec9c52f45b7037f30d88071c654048801c8cddca246b840d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.211101, -16.577269, -68.076403, -16.446103]
---

# Rellenos sanitarios de las ciudades de La Paz y El Alto_ 2011

Este mapa representa la ubicación geográfica e informacion sobre los rellenos sanitarios utilizados por los municipios de La Paz y El Alto siendo una técnica de disposición final de los residuos solidos en el suelo que no genera peligro para la salud o la seguridad pública. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:rellenos_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.211101, -16.577269, -68.076403, -16.446103]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rellenos_lpea`).
[^metadata]: Metadatos de geonode:rellenos_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rellenos_lpea/datapackage.json`).
