---
type: "Dataset"
title: "Municipios de Intervención APS -SA, Bolivia 2020"
description: "El mapa muestra los 36 municipios de intervención del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA) en donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), estos municipios se encuentran en 4 departamentos: La Paz (con 4 municipios), Oruro (3), Potosí…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/metadata.json"
    title: "Metadatos de geonode:municipios_aps_sa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios de Intervención APS -SA, Bolivia 2020"
    alt_label:
      - "geonode:municipios_aps_sa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 733458
      sha256: "236f6d215575d1b15d85f50ba250c5f44c70770fafb59e0d2e21b773b1ea0a4a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1829726
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139142
      sha256: "c584d5eeca28ab03f1e47d646c6986463301cb3b4147368ae33ddee6e0080191"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115624, -19.085892, -64.813103, -15.779917]
---

# Municipios de Intervención APS -SA, Bolivia 2020

El mapa muestra los 36 municipios de intervención del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA) en donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), estos municipios se encuentran en 4 departamentos: La Paz (con 4 municipios), Oruro (3), Potosí (10), Chuquisaca (1) y Cochabamba (18).  Para la implementación del APS-SA se identifican 36 Municipios y que se constituyen en la zona de intervención, en tales municipios se observan situaciones muy diversas de migración, vulnerabilidad y condiciones socio económicas, habiendo sido clasificados en tres categorías, desde los municipios con mayor migración y más vulnerables hasta los de menos migración y vulnerables, de tal manera que el programa pueda focalizar y concentrar desde el principio sus esfuerzos en los Municipios más frágiles. Información obtenida de FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `geonode:municipios_aps_sa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.115624, -19.085892, -64.813103, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_aps_sa`).
[^metadata]: Metadatos de geonode:municipios_aps_sa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_aps_sa/datapackage.json`).
