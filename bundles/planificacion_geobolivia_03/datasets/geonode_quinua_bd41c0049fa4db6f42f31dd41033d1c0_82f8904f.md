---
type: "Dataset"
title: "Producción de Quinua con Cáscara en el Departamento de La Paz"
description: "La producción de este cultivo en el Departamento se extiende desde la zona de los Valles Cerrados, Altiplano Norte y Altiplano Central. Se puede identificar dos zonas potenciales de producción de este cultivo en el Departamento. La primera, se ubica al este de la zona del Altiplano Central (centr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/metadata.json"
    title: "Metadatos de geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Quinua con Cáscara en el Departamento de La Paz"
    alt_label:
      - "geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 968416
      sha256: "b7b7b9ed27ba1bc5a7be0b5dadb72ec13a3e122b37b00d78c8076025c988850e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2401679
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193549
      sha256: "56a281879baf30ee57e9a47fe0a6078e9ff0a25e4ab8fede78c33f4a8aa4841a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.815678, -14.783437]
---

# Producción de Quinua con Cáscara en el Departamento de La Paz

La producción de este cultivo en el Departamento se extiende desde la zona de los Valles Cerrados, Altiplano Norte y Altiplano Central. Se puede identificar dos zonas potenciales de producción de este cultivo en el Departamento. La primera, se ubica al este de la zona del Altiplano Central (centro hacia el este), mientras que la otra zona, se centra en los municipios circundantes al lago Titicaca desplazándose hacia el sur, en el Altiplano Norte. Los municipios de Patacamaya, Umala, Sicasica, Pucarani, Batallas, Papel Pampa, Viacha y Ayo Ayo representan a los municipios con mayor producción de Quinua, con el 66% del total.

## Ficha técnica

- **Capa original:** `geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.815678, -14.783437]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f`).
[^metadata]: Metadatos de geonode:quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_bd41c0049fa4db6f42f31dd41033d1c0_82f8904f/datapackage.json`).
