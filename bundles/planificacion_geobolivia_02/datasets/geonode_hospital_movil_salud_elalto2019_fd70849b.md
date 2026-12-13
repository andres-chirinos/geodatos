---
type: "Dataset"
title: "XVII Feria de Atención Gratuita del Sistema Único de Salud en la ciudad de El Alto, Bolivia (2019)"
description: "Información geoespacial de la localización de la Unidad Educativa \"Simón Bolivar\", en la zona Bolivar D (Distrito 2) calle 134 esquina avenida Tiahuanacu, en la ciudad de El Alto, donde se realizará la XVII feria de atención gratuita del Sistema Único de Salud (SUS) y contará con el Hospital Móvil…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/metadata.json"
    title: "Metadatos de geonode:hospital_movil_salud_elalto2019_fd70849b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "XVII Feria de Atención Gratuita del Sistema Único de Salud en la ciudad de El Alto, Bolivia (2019)"
    alt_label:
      - "geonode:hospital_movil_salud_elalto2019_fd70849b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4439
      sha256: "ad336bb9782a1c66c9d8cda00660c77be25acfd73974eafe6639a0ca5bf33173"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 996
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16724
      sha256: "29fd5e113b90cac6d2e71973755ae56ea5bd93b9d34cf7996cfd3a81daf09d5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.175777, -16.527595, -68.174154, -16.526124]
---

# XVII Feria de Atención Gratuita del Sistema Único de Salud en la ciudad de El Alto, Bolivia (2019)

Información geoespacial de la localización de la Unidad Educativa "Simón Bolivar", en la zona Bolivar D (Distrito 2) calle 134 esquina avenida Tiahuanacu, en la ciudad de El Alto, donde se realizará la XVII feria de atención gratuita del Sistema Único de Salud (SUS) y contará con el Hospital Móvil que brindará atención médica gratuita en 24 especialidades y 10 servicios en salud, a partir del viernes 12 hasta el 14 de abril del presente año. La población podrá acceder sin costo a medicina interna, endocrinología, cardiología, neuro-pediatría, pediatría, dermatología, neurología, psiquiatría, hematología, gastroenterología, oftalmología, cirugía, nefrología, urología, reumatología, fisiatría, traumatología, otorrinolaringología, ginecología, imagenología, angiología, hematología, angiología y nefrología. Además de otros servicios gratuitos en odontología, medicina general, nutrición, laboratorio, ecografía, farmacia, electrocardiograma, enfermería, psicología y optometría. También habrá 30 buses odontológicos del Programa "Mi Sonrisa", que atenderá problemas buco dentales. Se desplazarán cerca de 700 profesionales entre especialistas, médicos generales, técnicos en salud y personal de apoyo. Requisito llevar el carnet de identidad, si no tiene carnet también se contará con brigadas del Servicio de Registro Cívico (Sereci) y del Servicio General de Identificación Personal (Segip). El proceso técnico de digitalización y georeferenciación fue realizado por GeoBolivia con el dato obtenido del Ministerio de Salud abril 2019.

## Ficha técnica

- **Capa original:** `geonode:hospital_movil_salud_elalto2019_fd70849b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.175777, -16.527595, -68.174154, -16.526124]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospital_movil_salud_elalto2019_fd70849b`).
[^metadata]: Metadatos de geonode:hospital_movil_salud_elalto2019_fd70849b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospital_movil_salud_elalto2019_fd70849b/datapackage.json`).
