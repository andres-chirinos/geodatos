---
type: "Dataset"
title: "Producción de Frijol en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados del Departamento. La zona de producción potencial del cultivo, se ubica en la zona de los Yungas del Norte, hacia el norte y nor-oeste. Los municipios de Apolo, Inquisivi, Guanay…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frijol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frijol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/metadata.json"
    title: "Metadatos de geonode:frijol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Frijol en el Departamento de La Paz"
    alt_label:
      - "geonode:frijol"
      - "geodatosbolivia_presidencia_geobolivia_geonode_frijol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frijol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 823899
      sha256: "a7fa7ed015957c0c96d09269cfc6dc26f467f7007943b328f96b5d296ddeee8c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frijol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1909260
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frijol/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124264
      sha256: "931454fb16501900b59366e7a0ee1bb4f63b7d96a4eca8754aca15f434ddca55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211988, -17.63193, -66.732113, -11.849681]
---

# Producción de Frijol en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados del Departamento. La zona de producción potencial del cultivo, se ubica en la zona de los Yungas del Norte, hacia el norte y nor-oeste. Los municipios de Apolo, Inquisivi, Guanay y Mocomoco, son los principales en la producción de Frijol, alcanzando al con 81 % del total. Sin embargo, sobresale como mayor productor el municipio de Apolo, cuya producción es el 47 % de manera individual.

## Ficha técnica

- **Capa original:** `geonode:frijol`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_frijol`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frijol)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-69.211988, -17.63193, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frijol) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frijol`).
[^metadata]: Metadatos de geonode:frijol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frijol/datapackage.json`).
