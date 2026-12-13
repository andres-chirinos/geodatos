---
type: "Dataset"
title: "Municipios Atendidos en Viviendas Sociales por Departamento desde 2006 al 2018_ Bolivia"
description: "El mapa muestra la cantidad de municipios atendidos por departamento desde el año 2006 al 2018, alcanzado una cobertura del 100% en los departamentos de Beni, Chuquisaca, Cochabamba, Potosí y Tarija, 98% en Santa Cruz, 97% en Oruro, 95% en La Paz y 73% en Pando. A nivel nacional se logro atender a…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/metadata.json"
    title: "Metadatos de geonode:municipal_cobertura_aev_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Atendidos en Viviendas Sociales por Departamento desde 2006 al 2018_ Bolivia"
    alt_label:
      - "geonode:municipal_cobertura_aev_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4139433
      sha256: "581f4e8f9ee52d4cf3047a69132b6b31e2eec15add5bc750817e88a71d935167"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084201
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 451238
      sha256: "d6640868a26b9ab53b79ff012e31a8add0cfc257c6e2581517168da8e1df5239"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Municipios Atendidos en Viviendas Sociales por Departamento desde 2006 al 2018_ Bolivia

El mapa muestra la cantidad de municipios atendidos por departamento desde el año 2006 al 2018, alcanzado una cobertura del 100% en los departamentos de Beni, Chuquisaca, Cochabamba, Potosí y Tarija, 98% en Santa Cruz, 97% en Oruro, 95% en La Paz y 73% en Pando. A nivel nacional se logro atender a 329 municipios que representa el 97 % de cobertura respecto a los 339 municipios del Estado Plurinacional de Bolivia, con los programas de vivienda social: Programa de Vivienda Social y Solidaria (PVS), Unidad Ejecutora de Viviendas de Emergencia (UEVE) y Agencia Estatal de Vivienda (AEVIVIENDA) . Dato de la Agencia Estatal de Vivienda a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:municipal_cobertura_aev_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipal_cobertura_aev_2018`).
[^metadata]: Metadatos de geonode:municipal_cobertura_aev_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipal_cobertura_aev_2018/datapackage.json`).
