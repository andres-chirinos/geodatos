---
type: "Dataset"
title: "Proyectos Cofinanciados por el FONADIN a través del Convenio APS-SA, Bolivia (2020)"
description: "Información geoespacial de los proyectos cofinanciados por el Fondo Nacional de Desarrollo Integral (FONADIN) a través del convenio del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA), la información contiene de las gestiones 2016 al 2019. El APS-SA “Fortalecimiento de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/metadata.json"
    title: "Metadatos de geonode:proyectos_fonadin_2020_aps_f7fe34fc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Cofinanciados por el FONADIN a través del Convenio APS-SA, Bolivia (2020)"
    alt_label:
      - "geonode:proyectos_fonadin_2020_aps_f7fe34fc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27285
      sha256: "0af71143c8eb21715058e3812d640f3caa1917469cebafa6988bbac00f16a029"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 198607
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39721
      sha256: "e0d2671cd974942751d3ba8db6b9345a3fc413252895d21b6368fa8083a2483f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.11462, -18.860643, -64.874411, -16.594982]
---

# Proyectos Cofinanciados por el FONADIN a través del Convenio APS-SA, Bolivia (2020)

Información geoespacial de los proyectos cofinanciados por el Fondo Nacional de Desarrollo Integral (FONADIN) a través del convenio del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA), la información contiene de las gestiones 2016 al 2019. El APS-SA “Fortalecimiento de la Agricultura Familiar y Soberanía Alimentaria en Zonas de Emigración Hacia Áreas de Producción de Coca en Bolivia” tiene por objetivo general el de: “Contribuir a la reducción de la pobreza (ODM 1a) y la inseguridad alimentaria (ODM 1c) en los municipios definidos como expulsores de mano de obra, apuntando a disminuir los flujos de migración hacia los municipios productores de coca”. Clasificación de los proyectos están en: Infraestructura y Productivo. Los tipos: Apícola, Apoyo a la producción de tarwi y trigo, Fortalecimiento Municipal Mancomunidad, Fortalecimiento Productivo, Ganadería, Hortalizas, Industrialización, Ovino, Piscícola, Puentes, Riego microriego, Vivero, frutales. Información obtenida del FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `geonode:proyectos_fonadin_2020_aps_f7fe34fc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 227
- **Extensión WGS84:** `[-67.11462, -18.860643, -64.874411, -16.594982]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_fonadin_2020_aps_f7fe34fc`).
[^metadata]: Metadatos de geonode:proyectos_fonadin_2020_aps_f7fe34fc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_fonadin_2020_aps_f7fe34fc/datapackage.json`).
