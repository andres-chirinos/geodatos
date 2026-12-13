---
type: "Dataset"
title: "Mapa de Sitios Arqueológicos en el Área Rural del Municipio de La Paz"
description: "El mapa muestra información espacial de la localización de los sitios arqueológicos en el área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/metadata.json"
    title: "Metadatos de geonode:sitios_arqueologicos_rural2wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Sitios Arqueológicos en el Área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:sitios_arqueologicos_rural2wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2761
      sha256: "0b760f3752d017ed69d2ac52a5c8d7d6268ae6c86bbea50c0288f066b8ba7c94"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2874
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17871
      sha256: "c704398e783a06472eeef06c76848088cf32a41aabde8ea8b35a5b635ae772d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.150558, -16.331626, -67.828344, -16.014085]
---

# Mapa de Sitios Arqueológicos en el Área Rural del Municipio de La Paz

El mapa muestra información espacial de la localización de los sitios arqueológicos en el área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:sitios_arqueologicos_rural2wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.150558, -16.331626, -67.828344, -16.014085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_arqueologicos_rural2wgs84`).
[^metadata]: Metadatos de geonode:sitios_arqueologicos_rural2wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_arqueologicos_rural2wgs84/datapackage.json`).
