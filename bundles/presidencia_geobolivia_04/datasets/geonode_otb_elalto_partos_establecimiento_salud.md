---
type: "Dataset"
title: "Mapa de partos realizados en un establecimiento de salud de la Ciudad de El Alto por OTB's, 2005"
description: "Este mapa presenta la distribución geográfica,de partos efectuados en un establecimiento de salud por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto, donde se puede observar el 50.6% en promedio de los partos se realizan en establecimientos de salud pero con situaciones muy var…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/metadata.json"
    title: "Metadatos de geonode:otb_elalto_partos_establecimiento_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de partos realizados en un establecimiento de salud de la Ciudad de El Alto por OTB's, 2005"
    alt_label:
      - "geonode:otb_elalto_partos_establecimiento_salud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176330
      sha256: "5e8a177a371897e9d8829b38d61cd47a8dc2aa736aefbc62aca86d86ee8afab2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 877196
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120329
      sha256: "6c2807929d95bc01fbf7facd07cf44724790cca41477c23459e17d5528fc1d87"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Mapa de partos realizados en un establecimiento de salud de la Ciudad de El Alto por OTB's, 2005

Este mapa presenta la distribución geográfica,de partos efectuados en un establecimiento de salud por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto,  donde se puede observar el 50.6%  en promedio de los partos se realizan en establecimientos de salud pero con situaciones muy variadas; cuanto mas se aleja hacia la periferia  del casco viejo, menor es la atención que tiene lugar en un establecimiento de salud, elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_partos_establecimiento_salud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_partos_establecimiento_salud`).
[^metadata]: Metadatos de geonode:otb_elalto_partos_establecimiento_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_partos_establecimiento_salud/datapackage.json`).
