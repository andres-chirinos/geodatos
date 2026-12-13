---
type: "Dataset"
title: "Municipios de Intervención áreas protegidas -SA, Bolivia (2020)"
description: "Información geoespacial de los 36 municipios de intervención del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA) en donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), estos municipios se encuentran en 4 departamentos: La Paz (con 4 municipios), Oruro (…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/metadata.json"
    title: "Metadatos de geonode:municipios_aps_sa_68a734f6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios de Intervención áreas protegidas -SA, Bolivia (2020)"
    alt_label:
      - "geonode:municipios_aps_sa_68a734f6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 694107
      sha256: "d83dd939cd7ebb5c606b425c6207a60a005837a06b6fcea36a5c5ffa5bfe9cd7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1830221
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139142
      sha256: "c584d5eeca28ab03f1e47d646c6986463301cb3b4147368ae33ddee6e0080191"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115624, -19.085892, -64.813103, -15.779917]
---

# Municipios de Intervención áreas protegidas -SA, Bolivia (2020)

Información geoespacial de los 36 municipios de intervención del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA) en donde interviene el Fondo Nacional de Desarrollo Integral (FONADIN), estos municipios se encuentran en 4 departamentos: La Paz (con 4 municipios), Oruro (3), Potosí (10), Chuquisaca (1) y Cochabamba (18). Para la implementación del APS-SA se identifican 36 Municipios y que se constituyen en la zona de intervención, en tales municipios se observan situaciones muy diversas de migración, vulnerabilidad y condiciones socio económicas, habiendo sido clasificados en tres categorías, desde los municipios con mayor migración y más vulnerables hasta los de menos migración y vulnerables, de tal manera que el programa pueda focalizar y concentrar desde el principio sus esfuerzos en los Municipios más frágiles. Información obtenida de FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `geonode:municipios_aps_sa_68a734f6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.115624, -19.085892, -64.813103, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_aps_sa_68a734f6`).
[^metadata]: Metadatos de geonode:municipios_aps_sa_68a734f6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_aps_sa_68a734f6/datapackage.json`).
