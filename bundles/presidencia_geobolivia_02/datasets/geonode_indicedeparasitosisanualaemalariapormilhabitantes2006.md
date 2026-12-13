---
type: "Dataset"
title: "Indice de parasitosis anual de malaria (por 1.000 habitantes) Bolivia, 2006"
description: "El mapa muestra la tasa de Incidencia Parasitaria Anual (IPA) a nivel municipal, definida en base al número de muestras hemáticas positivas (pruebas de sangre en laboratorio que presentan malaria) por mil habitantes. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, to…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/metadata.json"
    title: "Metadatos de geonode:indicedeparasitosisanualaemalariapormilhabitantes2006 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indice de parasitosis anual de malaria (por 1.000 habitantes) Bolivia, 2006"
    alt_label:
      - "geonode:indicedeparasitosisanualaemalariapormilhabitantes2006"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530864
      sha256: "7017c03e668acd025e2af535eb0c1f0f7b862fd4a7bc353e6e613d9a9c56f4f2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24567749
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Indice de parasitosis anual de malaria (por 1.000 habitantes) Bolivia, 2006

El mapa muestra  la tasa de Incidencia Parasitaria Anual (IPA) a nivel municipal, definida en base al número de muestras hemáticas  positivas (pruebas de sangre en laboratorio que presentan malaria) por mil habitantes. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Programa Nacional de Control de Malaria (Ministerio de Salud y Deportes) y proyecciones de población (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:indicedeparasitosisanualaemalariapormilhabitantes2006`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicedeparasitosisanualaemalariapormilhabitantes2006`).
[^metadata]: Metadatos de geonode:indicedeparasitosisanualaemalariapormilhabitantes2006 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicedeparasitosisanualaemalariapormilhabitantes2006/datapackage.json`).
