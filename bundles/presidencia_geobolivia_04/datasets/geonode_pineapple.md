---
type: "Dataset"
title: "Producción de Piña en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en gran medida en la zona de los Yungas del Norte. Al sur-este de la Amazonia también existe una zona con pot…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pineapple"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pineapple)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/metadata.json"
    title: "Metadatos de geonode:pineapple en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Piña en el Departamento de La Paz"
    alt_label:
      - "geonode:pineapple"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pineapple"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pineapple/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 696626
      sha256: "844d7a9e89c03d73cb0da4fb5562bca548251eeb7173e2936ec386f3a93a14fd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pineapple/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1485023
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pineapple/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102750
      sha256: "b48523d81ce789bd3c9563e751e45aaff418a862261b23cac65e3ed15e638339"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -17.312575, -66.732113, -11.849681]
---

# Producción de Piña en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en gran medida en la zona de los Yungas del Norte. Al sur-este de la Amazonia también existe una zona con potencial de producción. Los municipios de Palos Blancos, Apolo, Ixiamas, Teoponte y La Asunta, son los municipios con mayor porcentaje de producción, teniendo de manera conjunta el 67% de producción del departamento.

## Ficha técnica

- **Capa original:** `geonode:pineapple`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pineapple`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pineapple)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.115222, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pineapple) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pineapple`).
[^metadata]: Metadatos de geonode:pineapple en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pineapple/datapackage.json`).
