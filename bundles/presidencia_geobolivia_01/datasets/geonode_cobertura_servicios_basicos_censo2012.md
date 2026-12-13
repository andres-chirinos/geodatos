---
type: "Dataset"
title: "Indicadores Municipales de Cobertura de Servicios Básicos_ Bolivia 2012"
description: "El mapa muestra los indicadores municipales de cobertura de servicios básicos como ser; agua, saneamiento básico y energía eléctrica, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites municipales s…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/metadata.json"
    title: "Metadatos de geonode:cobertura_servicios_basicos_censo2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores Municipales de Cobertura de Servicios Básicos_ Bolivia 2012"
    alt_label:
      - "geonode:cobertura_servicios_basicos_censo2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7435911
      sha256: "39af50b0b0febec24d5adfcf0f16a4789e06e6f503ed59765b2da2c944cc5a5d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19823417
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1188597
      sha256: "7a19b2df93a7c54147bbabfb5c5294a5cd82ce837f0bf40cd8f298178b01448d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Indicadores Municipales de Cobertura de Servicios Básicos_ Bolivia 2012

El mapa muestra los indicadores municipales de cobertura de servicios básicos como ser; agua, saneamiento básico y energía eléctrica, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites municipales solo son de carácter "referencial" y no tiene ningún valor jurídico legal.

## Ficha técnica

- **Capa original:** `geonode:cobertura_servicios_basicos_censo2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_servicios_basicos_censo2012`).
[^metadata]: Metadatos de geonode:cobertura_servicios_basicos_censo2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_servicios_basicos_censo2012/datapackage.json`).
