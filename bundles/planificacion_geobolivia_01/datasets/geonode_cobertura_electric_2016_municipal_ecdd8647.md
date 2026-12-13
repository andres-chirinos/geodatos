---
type: "Dataset"
title: "Cobertura Municipal de Energía eléctrica Bolivia (2016)"
description: "Información geoespacial del Servicio Básico de Electricidad a nivel Municipal en Bolivia para el año 2016, se determinó el dato del número de hogares de cada municipio a partir de las proyecciones realizadas por el Instituto Nacional de Estadística INE y el número de hogares con electricidad a part…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/metadata.json"
    title: "Metadatos de geonode:cobertura_electric_2016_municipal_ecdd8647 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Municipal de Energía eléctrica Bolivia (2016)"
    alt_label:
      - "geonode:cobertura_electric_2016_municipal_ecdd8647"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7731064
      sha256: "a3f8b5512e5852110dd3e3585d9acbf32e70c98f5873de4d3eedbdf1b533a114"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24897727
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1964109
      sha256: "333cece1891870be38ad735d9da78cf6b500af466b3592388f6d4208f927eb9e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Cobertura Municipal de Energía eléctrica Bolivia (2016)

Información geoespacial del Servicio Básico de Electricidad a nivel Municipal en Bolivia para el año 2016, se determinó el dato del número de hogares de cada municipio a partir de las proyecciones realizadas por el Instituto Nacional de Estadística INE y el número de hogares con electricidad a partir de los datos de número de usuarios de la categoría residencial enviados por las empresas distribuidoras a noviembre de 2016. Elaborado por el Viceministerio de Electricidad y Energías Alternativas.

## Ficha técnica

- **Capa original:** `geonode:cobertura_electric_2016_municipal_ecdd8647`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 484
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cobertura_electric_2016_municipal_ecdd8647`).
[^metadata]: Metadatos de geonode:cobertura_electric_2016_municipal_ecdd8647 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cobertura_electric_2016_municipal_ecdd8647/datapackage.json`).
