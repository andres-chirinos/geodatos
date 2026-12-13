---
type: "Dataset"
title: "Localización Oficinas del Prorevi_ Bolivia 2018"
description: "El mapa muestra la localización de las 9 oficinas del \"Programa de Regularización de Derecho Propietario sobre Vivienda\" (PROREVI) en el territorio nacional. El objetivo del PROREVI es regularizar el Derecho Propietario de las personas naturales que se encuentran en posesión continua, pública, pací…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/metadata.json"
    title: "Metadatos de geonode:oficina_prorevi2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Oficinas del Prorevi_ Bolivia 2018"
    alt_label:
      - "geonode:oficina_prorevi2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4119
      sha256: "efec1449da33cb83fa62af890fda1c30f88e062e4ef60961cd234f5d8c642e13"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3624
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22142
      sha256: "c3f31dd1008c2dc140414e485e05fc411ca8ff4ffd6310e463a8fac914d9a7ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.75541, -21.53856, -63.1802, -11.01433]
---

# Localización Oficinas del Prorevi_ Bolivia 2018

El mapa muestra la localización de las 9 oficinas del "Programa de Regularización de Derecho Propietario sobre Vivienda" (PROREVI) en el territorio nacional. El objetivo del PROREVI es regularizar el Derecho Propietario de las personas naturales que se encuentran en posesión continua, pública, pacífica y de buena fe de un bien inmueble destinado a vivienda, ubicada dentro del radio o área urbana. El Programa de Regularización del Derecho Propietario Sobre Bienes Inmuebles Urbanos Destinados a Vivienda – PROREVI, esta bajo la tuición del Ministerio de Obras Públicas Servicios y Vivienda a través del Viceministerio de Vivienda y Urbanismo, tiene las siguientes funciones: a) Difundir los objetivos, alcances y resultados del proceso de regularización; b) Asistencia técnica, capacitación y asesoramiento a los actores involucrados en el proceso de regularización; c) Seguimiento a los procesos de regularización; d) Diseño, creación e implementación del Sistema Informático de Registro; e) Verificar la información a objeto de evitar la doble regularización. Información obtenida del PROREVI, actualizado a junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:oficina_prorevi2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.75541, -21.53856, -63.1802, -11.01433]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_prorevi2018`).
[^metadata]: Metadatos de geonode:oficina_prorevi2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_prorevi2018/datapackage.json`).
