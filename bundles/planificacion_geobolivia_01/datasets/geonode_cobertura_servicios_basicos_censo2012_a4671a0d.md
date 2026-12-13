---
type: "Dataset"
title: "Indicadores Municipales de Cobertura de Servicios Básicos, Bolivia (2012)"
description: "Información geoespacial de los indicadores municipales de cobertura de servicios básicos como ser; agua, saneamiento básico y energía eléctrica, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites mu…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/metadata.json"
    title: "Metadatos de geonode:cobertura_servicios_basicos_censo2012_a4671a0d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores Municipales de Cobertura de Servicios Básicos, Bolivia (2012)"
    alt_label:
      - "geonode:cobertura_servicios_basicos_censo2012_a4671a0d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5979939
      sha256: "d5ee8e4f5c500ef355bc26385bb9a9a6d0f2cddf272479cae565b627497af22b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19828394
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1188597
      sha256: "7a19b2df93a7c54147bbabfb5c5294a5cd82ce837f0bf40cd8f298178b01448d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Indicadores Municipales de Cobertura de Servicios Básicos, Bolivia (2012)

Información geoespacial de los indicadores municipales de cobertura de servicios básicos como ser; agua, saneamiento básico y energía eléctrica, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites municipales solo son de carácter "referencial" y no tiene ningún valor jurídico legal.

## Ficha técnica

- **Capa original:** `geonode:cobertura_servicios_basicos_censo2012_a4671a0d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_servicios_basicos_censo2012_a4671a0d`).
[^metadata]: Metadatos de geonode:cobertura_servicios_basicos_censo2012_a4671a0d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_servicios_basicos_censo2012_a4671a0d/datapackage.json`).
