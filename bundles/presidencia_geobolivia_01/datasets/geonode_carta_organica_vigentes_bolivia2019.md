---
type: "Dataset"
title: "Cartas Orgánicas Municipales Vigentes_ Bolivia 2019"
description: "El mapa muestra las 24 cartas orgánicas municipales aprobadas en 6 departamentos: Santa Cruz tiene 9 municipios (Puerto Quijarro, El Torno, San Juan, Buena Vista, Vallegrande, Postrervalle, Yapacaní, Mairana, El Puente), Cochabamba tiene 7 municipios (Sicaya, Arque, Totora, Tacopaya, Cocapata, Shin…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/metadata.json"
    title: "Metadatos de geonode:carta_organica_vigentes_bolivia2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cartas Orgánicas Municipales Vigentes_ Bolivia 2019"
    alt_label:
      - "geonode:carta_organica_vigentes_bolivia2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 966304
      sha256: "0f12bb25290ce84c4a3fb2062a4efda92c60794c94fdabfd8496d655c438e4b4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1907782
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82910
      sha256: "ce85d2b4610c6e6987821ea44db390bb80e2b7fb7a89bf691c15a3eeb78183ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.185083, -21.862547, -57.454434, -15.331044]
---

# Cartas Orgánicas Municipales Vigentes_ Bolivia 2019

El mapa muestra las 24 cartas orgánicas municipales aprobadas en 6 departamentos: Santa Cruz tiene 9 municipios (Puerto Quijarro, El Torno, San Juan, Buena Vista, Vallegrande, Postrervalle, Yapacaní, Mairana, El Puente), Cochabamba tiene 7 municipios (Sicaya, Arque, Totora, Tacopaya, Cocapata, Shinahota, Mizque), La Paz tiene 3 ( Cajuata, Achocalla, Alto Beni), Chuquisaca tiene 3 (San Lucas, Alcalá, Zudañez), Potosí tiene 1 (Chuquihuta Ayllu Jucumani) y Tarija tiene 1 municipio (Uriondo). Dato obtenido del Viceministerio de Autonomías, a junio 2019

## Ficha técnica

- **Capa original:** `geonode:carta_organica_vigentes_bolivia2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-68.185083, -21.862547, -57.454434, -15.331044]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_vigentes_bolivia2019`).
[^metadata]: Metadatos de geonode:carta_organica_vigentes_bolivia2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_vigentes_bolivia2019/datapackage.json`).
