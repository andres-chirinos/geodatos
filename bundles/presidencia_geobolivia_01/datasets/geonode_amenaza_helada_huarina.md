---
type: "Dataset"
title: "Mapa de amenaza por helada del Municipio de Huarina_ 2012"
description: "El mapa presenta el grado de amenaza por heladas del Municipio de Huarina, originadas por el enfriamiento de la capa de aire próxima al suelo. Definida en base a la temperatura, extensión geográfica, intensidad, probabilidad de ocurrencia, frecuencia y duración del fenómeno. En base a las cuales se…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/metadata.json"
    title: "Metadatos de geonode:amenaza_helada_huarina en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza por helada del Municipio de Huarina_ 2012"
    alt_label:
      - "geonode:amenaza_helada_huarina"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16449
      sha256: "d8bc788bb16ddd6fe4aa3a03e24d04a1bb8c58b8ea8426a18047d2f82fa554de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32836
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36069
      sha256: "2f86f0571aeffc17bf3e3748dcbf88ceb395277ba1a762cf04fe2fc12993403b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.701023, -16.25296, -68.509273, -16.081816]
---

# Mapa de amenaza por helada del Municipio de Huarina_ 2012

El mapa presenta el grado de amenaza por heladas del Municipio de Huarina, originadas por el enfriamiento de la capa de aire próxima al suelo. Definida en base a la temperatura, extensión geográfica, intensidad, probabilidad de ocurrencia, frecuencia y duración del fenómeno. En base a las cuales se identifican cuatro categorías: Muy alta, Alta, Media y Baja. Elaborado por el programa de Promoción de la Sustentabilidad y Conocimientos Compartidos - PROSUCO con intervención del Programa de Reducción de Riesgos y Desastres PRRD III componente 2, en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:amenaza_helada_huarina`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.701023, -16.25296, -68.509273, -16.081816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_helada_huarina`).
[^metadata]: Metadatos de geonode:amenaza_helada_huarina en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_helada_huarina/datapackage.json`).
