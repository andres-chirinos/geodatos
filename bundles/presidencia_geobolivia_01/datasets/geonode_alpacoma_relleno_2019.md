---
type: "Dataset"
title: "Localización del Deslizamiento del Relleno Sanitario de Alpacoma - Ciudad de La Paz_ Bolivia 2019"
description: "El mapa muestra la localización del deslizamiento ocurrido en el relleno sanitario de Alpacoma en fecha 15 de enero por la noche del presente año, ubicado en el municipio de La Paz, el relleno sanitario es un espacio donde se depositan los residuos sólidos después de haber recibido determinados tra…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/metadata.json"
    title: "Metadatos de geonode:alpacoma_relleno_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización del Deslizamiento del Relleno Sanitario de Alpacoma - Ciudad de La Paz_ Bolivia 2019"
    alt_label:
      - "geonode:alpacoma_relleno_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4380
      sha256: "293fda14ec6c392fa90ba888e1a11432191dcec1a00131724ad0424a92206944"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1883
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17219
      sha256: "e5fcbdaa9fbc4bd576bc16f2ed4df7a85617ec7829772414b8b236fa7f39cadf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132273, -16.563977, -68.123403, -16.551046]
---

# Localización del Deslizamiento del Relleno Sanitario de Alpacoma - Ciudad de La Paz_ Bolivia 2019

El mapa muestra la localización del deslizamiento ocurrido en el relleno sanitario de Alpacoma en fecha 15 de enero por la noche del presente año, ubicado en el municipio de La Paz, el relleno sanitario es un espacio donde se depositan los residuos sólidos después de haber recibido determinados tratamientos, esta en operaciones aproximadamente desde el año 2003 y recibe cerca de 560 toneladas de desechos por día, su vida útil es hasta 2020 y llegaría a contener 3.310.000 toneladas. Sucedió que la basura que se acumula en celdas, que son espacios en los que se colocan los desperdicios, formando una suerte de terrazas en forma de gradas, una de estas, casi en la cima, se deslizó ocasionando que cerca a 15 toneladas de desechos se derramen esparcidos en un kilómetro. Afecto a las poblaciones circundantes al relleno de Alpacoma produciendo dolores de cabeza, náuseas, sobre todo en menores de edad producto de la inhalación de la liberación de toxinas al medio ambiente. La empresa Tersa es quien administra el relleno sanitario y tiene contrato con la Alcaldía de La Paz.

## Ficha técnica

- **Capa original:** `geonode:alpacoma_relleno_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.132273, -16.563977, -68.123403, -16.551046]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_alpacoma_relleno_2019`).
[^metadata]: Metadatos de geonode:alpacoma_relleno_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_alpacoma_relleno_2019/datapackage.json`).
