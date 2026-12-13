---
type: "Dataset"
title: "Producción de Quinua con Cáscara en el Departamento de La Paz"
description: "La producción de este cultivo en el Departamento se extiende desde la zona de los Valles Cerrados, Altiplano Norte y Altiplano Central. Se puede identificar dos zonas potenciales de producción de este cultivo en el Departamento. La primera, se ubica al este de la zona del Altiplano Central (centr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/metadata.json"
    title: "Metadatos de geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Quinua con Cáscara en el Departamento de La Paz"
    alt_label:
      - "geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0"
      - "geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1081330
      sha256: "74cac5a7a329a296cdb972f4465ff381f05d8ba3a02e689eb27fddce81ae6888"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2400806
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193549
      sha256: "56a281879baf30ee57e9a47fe0a6078e9ff0a25e4ab8fede78c33f4a8aa4841a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.815678, -14.783437]
---

# Producción de Quinua con Cáscara en el Departamento de La Paz

La producción de este cultivo en el Departamento se extiende desde la zona de los Valles Cerrados, Altiplano Norte y Altiplano Central. Se puede identificar dos zonas potenciales de producción de este cultivo en el Departamento. La primera, se ubica al este de la zona del Altiplano Central (centro hacia el este), mientras que la otra zona, se centra en los municipios circundantes al lago Titicaca desplazándose hacia el sur, en el Altiplano Norte. Los municipios de Patacamaya, Umala, Sicasica, Pucarani, Batallas, Papel Pampa, Viacha y Ayo Ayo representan a los municipios con mayor producción de Quinua, con el 66% del total.

## Ficha técnica

- **Capa original:** `geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.815678, -14.783437]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0`).
[^metadata]: Metadatos de geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0/datapackage.json`).
