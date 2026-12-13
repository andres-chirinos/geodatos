---
type: "Dataset"
title: "Cuencas priorizadas como desove del Dorado"
description: "El dorado (Brachyplatystoma rousseauxii) es una de las especies de peces amazónicos más amenazadas por sus largas migraciones."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/metadata.json"
    title: "Metadatos de geonode:19_zonas_desove_dorado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas priorizadas como desove del Dorado"
    alt_label:
      - "geonode:19_zonas_desove_dorado"
      - "geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62518
      sha256: "377d9d1f17a603f590e51e034f285a1c85e796c4ce9efc4f79f0c4123ed328ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 141557
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37199
      sha256: "ce406d9014dc90993f743bf6944ab88bba3873b9d69095a953cd5809b45e32cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.067236, -19.091667, -62.920833, -13.161933]
---

# Cuencas priorizadas como desove del Dorado

El dorado (Brachyplatystoma rousseauxii) es una de las especies de peces amazónicos más amenazadas por sus largas migraciones.

## Ficha técnica

- **Capa original:** `geonode:19_zonas_desove_dorado`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.067236, -19.091667, -62.920833, -13.161933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_19_zonas_desove_dorado`).
[^metadata]: Metadatos de geonode:19_zonas_desove_dorado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_19_zonas_desove_dorado/datapackage.json`).
