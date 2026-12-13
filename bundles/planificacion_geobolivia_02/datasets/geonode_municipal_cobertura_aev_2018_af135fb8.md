---
type: "Dataset"
title: "Municipios Atendidos en Viviendas Sociales por Departamento desde 2006 al 2018, Bolivia"
description: "Información geoespacial de la cantidad de municipios atendidos por departamento desde el año 2006 al 2018, alcanzado una cobertura del 100% en los departamentos de Beni, Chuquisaca, Cochabamba, Potosí y Tarija, 98% en Santa Cruz, 97% en Oruro, 95% en La Paz y 73% en Pando. A nivel nacional se logro…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/metadata.json"
    title: "Metadatos de geonode:municipal_cobertura_aev_2018_af135fb8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Atendidos en Viviendas Sociales por Departamento desde 2006 al 2018, Bolivia"
    alt_label:
      - "geonode:municipal_cobertura_aev_2018_af135fb8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836893
      sha256: "4579d043f2083b9a9fa494c66d012dc4085cf11c6ac3ea943809f3660c5cb752"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084388
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 451238
      sha256: "d6640868a26b9ab53b79ff012e31a8add0cfc257c6e2581517168da8e1df5239"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Municipios Atendidos en Viviendas Sociales por Departamento desde 2006 al 2018, Bolivia

Información geoespacial de la cantidad de municipios atendidos por departamento desde el año 2006 al 2018, alcanzado una cobertura del 100% en los departamentos de Beni, Chuquisaca, Cochabamba, Potosí y Tarija, 98% en Santa Cruz, 97% en Oruro, 95% en La Paz y 73% en Pando. A nivel nacional se logro atender a 329 municipios que representa el 97 % de cobertura respecto a los 339 municipios del Estado Plurinacional de Bolivia, con los programas de vivienda social: Programa de Vivienda Social y Solidaria (PVS), Unidad Ejecutora de Viviendas de Emergencia (UEVE) y Agencia Estatal de Vivienda (AEVIVIENDA) . Dato de la Agencia Estatal de Vivienda a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:municipal_cobertura_aev_2018_af135fb8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipal_cobertura_aev_2018_af135fb8`).
[^metadata]: Metadatos de geonode:municipal_cobertura_aev_2018_af135fb8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipal_cobertura_aev_2018_af135fb8/datapackage.json`).
