---
type: "Dataset"
title: "Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH), Bolivia (2018)"
description: "La Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH), conformada por 4 regiones y 29 Municipios. Región Chaco (5 Municipios: Huacareta, Huacaya, Macharetí, Monteagudo, Muyupampa). Región Cintis (7 Municipios: Camargo, Culpina, Incahuasi, Las Carreras, San Lucas, Villa Abecia, Vil…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/metadata.json"
    title: "Metadatos de geonode:region_chuquisaca_2018_713ad498 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH), Bolivia (2018)"
    alt_label:
      - "geonode:region_chuquisaca_2018_713ad498"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 720858
      sha256: "eefc180b5856e7b9a72af49729d5de51e46f2a1d1c55882e2ee739a5cf8f2f24"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1853820
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 154879
      sha256: "153a75d9f6f3a63d15cc90b94f16b02509ff40606934e2968cab9df8bed8aa96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.695564, -21.517323, -62.179371, -18.347009]
---

# Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH), Bolivia (2018)

La Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH), conformada por 4 regiones y 29 Municipios. Región Chaco (5 Municipios: Huacareta, Huacaya, Macharetí, Monteagudo, Muyupampa). Región Cintis (7 Municipios: Camargo, Culpina, Incahuasi, Las Carreras, San Lucas, Villa Abecia, Villa Charcas). Región Centro (8 Municipios: Azurduy, El Villar, Padilla, Sopachuy, Tarvita, Tomina, Villa Alcalá, Villa Serrano). Región Norte (9 Municipios: Icla, Mojocoya, Poroma, Presto, Sucre, Tarabuco, Yamparáez, Yotala, Zudañez). La AMDECH asocia a todos los Gobiernos Municipales del Departamento, representa, defiende, protege, gestiona las demandas e intereses de los Gobiernos Municipales y presta servicios para el fortalecimiento municipal, con gestión de calidad bajo principios de eficiencia y eficacia para lograr administraciones públicas de excelencia propugnando la autonomía municipal plena y el desarrollo de sus asociados para generar bienestar de los habitantes de cada municipio, respetando la pluralidad cultural. Los límites municipales solo son de carácter referencial. Dato obtenido de la AMDECH a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:region_chuquisaca_2018_713ad498`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-65.695564, -21.517323, -62.179371, -18.347009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_chuquisaca_2018_713ad498`).
[^metadata]: Metadatos de geonode:region_chuquisaca_2018_713ad498 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_chuquisaca_2018_713ad498/datapackage.json`).
