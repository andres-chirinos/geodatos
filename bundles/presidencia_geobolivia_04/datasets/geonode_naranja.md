---
type: "Dataset"
title: "Producción de Naranja en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica de gran medida en el este y sur-este de la zona de los Yungas del Norte. Los municipios de Palos Blancos, A…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_naranja"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_naranja)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/metadata.json"
    title: "Metadatos de geonode:naranja en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Naranja en el Departamento de La Paz"
    alt_label:
      - "geonode:naranja"
      - "geodatosbolivia_presidencia_geobolivia_geonode_naranja"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_naranja/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 788699
      sha256: "4dd46126adb2c59fc6abe61dd6d47d5b4a7eb4358141801d282f312343405313"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_naranja/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1917401
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_naranja/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121970
      sha256: "8b7b4e1aed3a5ff6bc8201a6bf03258479247ed9593aeb8de17bb8c2dad97168"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Naranja en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica de gran medida en el este y sur-este de la zona de los Yungas del Norte. Los municipios de Palos Blancos, Alto Beni, Caranavi y Coroico son los municipios con mayor producción de Naranja, con el 95% del total. La producción de naranja en el municipio de Palos Blancos es significativamente importante llegando al 71% de producción al nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:naranja`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_naranja`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_naranja)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_naranja) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_naranja`).
[^metadata]: Metadatos de geonode:naranja en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_naranja/datapackage.json`).
