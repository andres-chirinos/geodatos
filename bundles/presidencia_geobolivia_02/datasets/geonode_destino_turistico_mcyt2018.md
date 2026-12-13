---
type: "Dataset"
title: "Localización de 15 Destinos Turísticos de Bolivia 2019"
description: "El mapa muestra la localización de los 15 destinos turísticos del Estado Plurinacional de Bolivia, es una política del Ministerio de Culturas y Turismo, promocionar y dar a conocer los 15 destinos que no solo se refieren a lugares geográficos, sino que abarcan pueblos, comunidades, costumbres y cam…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/metadata.json"
    title: "Metadatos de geonode:destino_turistico_mcyt2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de 15 Destinos Turísticos de Bolivia 2019"
    alt_label:
      - "geonode:destino_turistico_mcyt2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3426
      sha256: "bbd3d11b6c370c90253f48f7e2f5dfc41648bf6348e57dcf1256f876fce7606f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5127
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19508
      sha256: "c93e6d4b1dd00584294b447d1a818319bd620b6654d51ea11de21f1949847dea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.114791, -22.798451, -59.790851, -10.737022]
---

# Localización de 15 Destinos Turísticos de Bolivia 2019

El mapa muestra la localización de los 15 destinos turísticos del Estado Plurinacional de Bolivia, es una política del Ministerio de Culturas y Turismo, promocionar y dar a conocer los 15 destinos que no solo se refieren a lugares geográficos, sino que abarcan pueblos, comunidades, costumbres y caminos que los rodean, los sitios son: Lago Titicaca, Salar de Uyuni y las lagunas, Potosí - Sucre, Toro Toro, El madidi y las Pampas Amazónicas, las Misiones Jesuíticas, Oruro y la Cordillera Real, los tres parques nacionales del Chapare, Cochabamba, Chaco, Pantanal, el norte Amazónico, la ruta del Vino y la ruta del Che. El 12 de enero, mediante la Ley 578 del 10 de octubre de 2015, se celebra el Día nacional de Turismo y que este año (2019) lleva el denominativo “Desbloquéate, viaja planificado”, explicó la jefa de Promoción Turística, del Ministerio de Culturas y Turismo, el objetivo principal es incentivar el turismo interno planificado. Información obtenida del Ministerio de Culturas y Turismo, actualizada hasta enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:destino_turistico_mcyt2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.114791, -22.798451, -59.790851, -10.737022]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_destino_turistico_mcyt2018`).
[^metadata]: Metadatos de geonode:destino_turistico_mcyt2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destino_turistico_mcyt2018/datapackage.json`).
