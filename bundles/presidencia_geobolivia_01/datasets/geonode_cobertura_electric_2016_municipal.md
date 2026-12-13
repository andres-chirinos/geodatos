---
type: "Dataset"
title: "Cobertura Municipal de Energía Eléctrica, Bolivia 2016"
description: "Cobertura del Servicio Básico de Electricidad a nivel Municipal en Bolivia para el año 2016, se determinó el dato del número de hogares de cada municipio a partir de las proyecciones realizadas por el Instituto Nacional de Estadística INE y el número de hogares con electricidad a partir de los dato…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/metadata.json"
    title: "Metadatos de geonode:cobertura_electric_2016_municipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Municipal de Energía Eléctrica, Bolivia 2016"
    alt_label:
      - "geonode:cobertura_electric_2016_municipal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9689752
      sha256: "26292d6f1bbed354fae244ee0993916828625a7327a5d2918b1abb25d272b6d2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24890575
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1964109
      sha256: "333cece1891870be38ad735d9da78cf6b500af466b3592388f6d4208f927eb9e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Cobertura Municipal de Energía Eléctrica, Bolivia 2016

Cobertura del Servicio Básico de Electricidad a nivel Municipal en Bolivia para el año 2016, se determinó el dato del número de hogares de cada municipio a partir de las proyecciones realizadas por el Instituto Nacional de Estadística INE y el número de hogares con electricidad a partir de los datos de número de usuarios de la categoría residencial enviados por las empresas distribuidoras a noviembre de 2016. Elaborado por el Viceministerio de Electricidad y Energías Alternativas.

## Ficha técnica

- **Capa original:** `geonode:cobertura_electric_2016_municipal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 484
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_electric_2016_municipal`).
[^metadata]: Metadatos de geonode:cobertura_electric_2016_municipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_electric_2016_municipal/datapackage.json`).
