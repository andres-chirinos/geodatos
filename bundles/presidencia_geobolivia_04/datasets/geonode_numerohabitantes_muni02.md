---
type: "Dataset"
title: "Mapa de densidad demográfica por municipios_ Bolivia 2002"
description: "El mapa presenta la distribución geográfica del numero de habitantes por municipios, la información empleada tuvo como fuente, datos del INE que fue ordenada de mayor a menor, una categoría que va desde > a 500001 a <a 5000 habitantes y así poder identificar grupos poblacionales que tengan relación…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/metadata.json"
    title: "Metadatos de geonode:numerohabitantes_muni02 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de densidad demográfica por municipios_ Bolivia 2002"
    alt_label:
      - "geonode:numerohabitantes_muni02"
      - "geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1144463
      sha256: "3a3e9080812d16a2d3b57937deb768e5e622bd1f74c0e933744ccadb19ad6da2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3441115
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 383599
      sha256: "cea89ad3e59c3d520d5f73eb98363ab6c1457b27ff33940f0f5bb6818f45fc0e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de densidad demográfica por municipios_ Bolivia 2002

El mapa presenta la distribución geográfica del numero de habitantes por municipios, la información empleada tuvo como fuente, datos del INE que fue ordenada de mayor a menor, una categoría que va desde > a 500001 a <a 5000 habitantes y así poder identificar grupos poblacionales que tengan relación con ciertas categorías utilizadas para determinar el tipo asentamiento humano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:numerohabitantes_muni02`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 318
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_numerohabitantes_muni02`).
[^metadata]: Metadatos de geonode:numerohabitantes_muni02 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_numerohabitantes_muni02/datapackage.json`).
