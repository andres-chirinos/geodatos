---
type: "Dataset"
title: "Plantilla para visualización de los 314 municipios de Bolivia el año 1997"
description: "La presente plantilla trata de mostrar los 339 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 1997."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/metadata.json"
    title: "Metadatos de geonode:314_municipios_1997 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantilla para visualización de los 314 municipios de Bolivia el año 1997"
    alt_label:
      - "geonode:314_municipios_1997"
      - "geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9545948
      sha256: "dfb51e25c0a7c69b71c5d7c80c521a495f15d14dac96d2793c70a8ef279c525a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48857790
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1998125
      sha256: "12218a4a3f849c99961d856c27e811b63822574e39f83b9281d922876adc0745"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643758, -22.903359, -57.453443, -9.666254]
---

# Plantilla para visualización de los 314 municipios de Bolivia el año 1997

La presente plantilla trata de mostrar los 339 polígonos que conforman los municipios, la información base fue del Ministerio de Autonomías del año 1997.

## Ficha técnica

- **Capa original:** `geonode:314_municipios_1997`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 628
- **Extensión WGS84:** `[-69.643758, -22.903359, -57.453443, -9.666254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_314_municipios_1997`).
[^metadata]: Metadatos de geonode:314_municipios_1997 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_314_municipios_1997/datapackage.json`).
