---
type: "Dataset"
title: "Áreas de Recreación 2024"
description: "Servicios de Recreación: parques, centros comerciales, parques acuaticos, clubs nocturnos."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/metadata.json"
    title: "Metadatos de geonode:areas_de_recreacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de Recreación 2024"
    alt_label:
      - "geonode:areas_de_recreacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42860
      sha256: "c18886f36b07e7719ca41a5ed752f0899622e5cd4bf74ea64de58d87d0fc9387"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 531890
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43315
      sha256: "e247026a6fbb27e347f8c5c9e5d7894bc68d60b418702f7d5b975c69947ebae3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.759, -22.736, -57.709, -10.954]
---

# Áreas de Recreación 2024

Servicios de Recreación: parques, centros comerciales, parques acuaticos, clubs nocturnos.

## Ficha técnica

- **Capa original:** `geonode:areas_de_recreacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1859
- **Extensión WGS84:** `[-68.759, -22.736, -57.709, -10.954]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_recreacion`).
[^metadata]: Metadatos de geonode:areas_de_recreacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_recreacion/datapackage.json`).
