---
type: "Dataset"
title: "Mapa de Avanicos Aluviales en el Municipio de La Paz"
description: "El mapa muestra informacion de los abanicos aluviales, que son depósitos de detritos clásticos, que vistos en planta presentan formas característicamente cónicas. Este tipo de sistemas se desarrollan en las zonas aledañas a las porciones que delimitan los escarpes de altos morfológicos, en donde el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/metadata.json"
    title: "Metadatos de geonode:avanicos_aluvialeswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Avanicos Aluviales en el Municipio de La Paz"
    alt_label:
      - "geonode:avanicos_aluvialeswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 117216
      sha256: "34c527601aae21af8261d82d2133b150214bf1215c4422e45ba78aa13fe06700"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 307987
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48504
      sha256: "8c95a3b8cfa3176f2141a41c53a10a8d8ab4aaf1fae6acd91069c54053c8f6e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164224, -16.548753, -68.028077, -16.423334]
---

# Mapa de Avanicos Aluviales en el Municipio de La Paz

El mapa muestra informacion de los abanicos aluviales, que son depósitos de detritos clásticos, que vistos en planta presentan formas característicamente cónicas. Este tipo de sistemas se desarrollan en las zonas aledañas a las porciones que delimitan los escarpes de altos morfológicos, en donde el aporte de sedimentos es mucho mayor y las corrientes son confinadas a valles angostos que se tienen dentro de una cuenca adyacente, que existen en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:avanicos_aluvialeswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 397
- **Extensión WGS84:** `[-68.164224, -16.548753, -68.028077, -16.423334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_avanicos_aluvialeswgs84`).
[^metadata]: Metadatos de geonode:avanicos_aluvialeswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_avanicos_aluvialeswgs84/datapackage.json`).
