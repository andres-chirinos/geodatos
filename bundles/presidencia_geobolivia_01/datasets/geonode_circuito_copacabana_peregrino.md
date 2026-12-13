---
type: "Dataset"
title: "Dos Circuitos para el Peregrinaje al Santuario de Copacabana Departamento de La Paz, Bolivia 2019"
description: "El mapa muestra el recorrido de los dos circuitos para el peregrinaje al santuario de Copabacana que se realiza en semana santa, las rutas son: Tradicional (139 Km.) y Alterna (92 Km.). La primera comienza en la ciudad de El Alto en la tranca de Corapata y luego sigue por las comunidades: Patamanta…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/metadata.json"
    title: "Metadatos de geonode:circuito_copacabana_peregrino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Dos Circuitos para el Peregrinaje al Santuario de Copacabana Departamento de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:circuito_copacabana_peregrino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16770
      sha256: "bd51a8b10d2a9bf720b3abf514bde2447c7f79c177926ebbf1b3c00d1581cfd2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27502
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25680
      sha256: "441206a532f8c27cfcac483f0070ab5a736ebb01f921a8fd20e70afe27084f6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.085641, -16.503616, -68.162506, -16.141074]
---

# Dos Circuitos para el Peregrinaje al Santuario de Copacabana Departamento de La Paz, Bolivia 2019

El mapa muestra el recorrido de los dos circuitos para el peregrinaje al santuario de Copabacana que se realiza en semana santa, las rutas son: Tradicional (139 Km.) y Alterna (92 Km.). La primera comienza en la ciudad de El Alto en la tranca de Corapata y luego sigue por las comunidades: Patamanta, Batallas, Huarina, Huatajata, Compi y estrecho de Tiquina hasta llegar a Copacabana. La segunda se inicia en la tranca de Corapata, pero a la altura del cruce a Pucarani el peregrino debe caminar rumbo a ese municipio, más adelante para pasar a las islas Suriqui, Taquiri e Isicachi, deberá abordar una embarcación que le permitirá concluir el recorrido hasta Copacabana o sino deberá llegar hasta la comunidad de Santiago de Oje para continuar el camino a pie hasta Copacabana. Ambas rutas ofrecen mucho atractivo turístico y paisajístico, el peregrino podrá encontrar hospedaje, alimentación y atención médica, esta peregrinación se la realiza caminando o sino en bicicleta, puede durar de 3 días a 2 días. Información obtenida del Ministerio de Culturas y Turismo a abril 2019.

## Ficha técnica

- **Capa original:** `geonode:circuito_copacabana_peregrino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.085641, -16.503616, -68.162506, -16.141074]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_copacabana_peregrino`).
[^metadata]: Metadatos de geonode:circuito_copacabana_peregrino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_copacabana_peregrino/datapackage.json`).
