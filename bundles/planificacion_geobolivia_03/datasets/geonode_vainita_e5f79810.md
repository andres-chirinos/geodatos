---
type: "Dataset"
title: "Producción de Vainita en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, ambas se ubican en la zona de los Valles Cerrados, una con municipios al nor-oeste y la otra que se ubica al sur- este que colind…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/metadata.json"
    title: "Metadatos de geonode:vainita_e5f79810 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Vainita en el Departamento de La Paz"
    alt_label:
      - "geonode:vainita_e5f79810"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 355163
      sha256: "bf8b3af1acdbc5fac0babbb82a90888e3613246275391225703466915fdceeee"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 827728
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 95122
      sha256: "86322fe9ba7a6da7b96d61c14442e3ab46c30a3b35e4cec63df13a356c029e83"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.341008, -17.880641, -66.732113, -13.949214]
---

# Producción de Vainita en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, ambas se ubican en la zona de los Valles Cerrados, una con municipios al nor-oeste y la otra que se ubica al sur- este que colindan con municipios con potencial productivo, pero, que corresponden a la zona de los Yungas del Norte (sur-este de la zona). Los primeros cuatro municipios (Palca, Chuma, Cajuata y Luribay) son los más representativos en la producción de vainita, llegando a ser el 73% de la producción del departamento.

## Ficha técnica

- **Capa original:** `geonode:vainita_e5f79810`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-69.341008, -17.880641, -66.732113, -13.949214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vainita_e5f79810`).
[^metadata]: Metadatos de geonode:vainita_e5f79810 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vainita_e5f79810/datapackage.json`).
