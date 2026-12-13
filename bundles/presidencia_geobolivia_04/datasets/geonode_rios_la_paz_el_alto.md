---
type: "Dataset"
title: "Mapa de rios principales de las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa presenta la distribución y características de los principales afluentes de las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/metadata.json"
    title: "Metadatos de geonode:rios_la_paz_el_alto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de rios principales de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:rios_la_paz_el_alto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 112210
      sha256: "20b21c422f0a624bb74366bc754e47ade7fcf4f9d119786b0d84e945083b41b7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 240544
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43662
      sha256: "ca7e42a96e84f25d4f16a78ae3bf568c3d56a349b7b6e32db193a85a16564325"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.630186, -16.802859, -68.032681, -16.398309]
---

# Mapa de rios principales de las ciudades de La Paz y El Alto_ 2011

Este mapa presenta la distribución y características de los principales afluentes de las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:rios_la_paz_el_alto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 142
- **Extensión WGS84:** `[-68.630186, -16.802859, -68.032681, -16.398309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_la_paz_el_alto`).
[^metadata]: Metadatos de geonode:rios_la_paz_el_alto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_la_paz_el_alto/datapackage.json`).
