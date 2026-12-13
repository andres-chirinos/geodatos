---
type: "Dataset"
title: "Municipios afectados MDEF 23/04/2019"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_23042019_7243fe5c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios afectados MDEF 23/04/2019"
    alt_label:
      - "geonode:municipios_afectados_mdef_23042019_7243fe5c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3238779
      sha256: "37c5a2c105dd3ac4ea420652fd7414b26fc417a56b0bb1abaef4facefcbb217a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8787438
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 522108
      sha256: "fc7d6dd8c68fdfafb99bab6e98f14feace0167caa7c8e1618c0b733f9c66cbdd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -22.56565, -58.870367, -10.313477]
---

# Municipios afectados MDEF 23/04/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_23042019_7243fe5c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 117
- **Extensión WGS84:** `[-69.468839, -22.56565, -58.870367, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_23042019_7243fe5c`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_23042019_7243fe5c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_23042019_7243fe5c/datapackage.json`).
